#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R823 — pagination complète du canal mortgaalwsol : extraire tous les posts
contenant du متن («قال ابن عاصم» / bays avec *** ) et les indexer par mots-clés
des فصول recherchés (القوائق، موانع التكليف، الكبر، الصغر، الجنون، الخيار، العرف)."""
import re, json, subprocess, sys

KEYS = ['القوائق', 'موانع التكليف', 'الكبر', 'الصغر', 'الجنون', 'الخيار', 'العارف',
        'العرف', 'الصيغ', 'التعيين', 'التخيير', 'الكُلفة', 'الكلفة']
found = {}
cursor = 466
seen_posts = set()
for round_no in range(12):
    url = f'https://t.me/s/mortgaalwsol?before={cursor}'
    r = subprocess.run(['curl', '-sL', '--max-time', '40', url],
                       capture_output=True, text=True)
    h = r.stdout
    if len(h) < 5000:
        print(f'page before={cursor} vide/erreur ({len(h)} o)')
        break
    msgs = re.findall(r'data-post="mortgaalwsol/(\d+)".*?tgme_widget_message_text[^>]*>(.*?)</div>',
                      h, re.S)
    if not msgs:
        print(f'before={cursor} : aucun message')
        break
    ids = [int(m[0]) for m in msgs]
    for pid, body in msgs:
        if pid in seen_posts:
            continue
        seen_posts.add(pid)
        txt = re.sub(r'<br/?>', '\n', body)
        txt = re.sub(r'<[^>]+>', '', txt)
        if 'ابن عاصم' in txt or ('***' in txt) or '﴿' in txt:
            hits = [k for k in KEYS if k in txt]
            if hits:
                found[pid] = {'keys': hits, 'text': ' '.join(txt.split())[:400]}
    print(f'before={cursor} : ids {min(ids)}-{max(ids)} ({len(msgs)} msgs)')
    cursor = min(ids)
    if min(ids) <= 5:
        break

print(f'\nposts متن indexés : {len(seen_posts)} balayés, {len(found)} à mots-clés')
for pid in sorted(found):
    f = found[pid]
    print(f"id {pid} {f['keys'][:4]}: {f['text'][:150]}")
json.dump(found, open('/home/z/my-project/minhaj/tr-tmp/r823-canal-matn.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
