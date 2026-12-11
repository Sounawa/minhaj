#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R823-c — lister tous les posts متن des plages 145-175 (les trois فصول) et
compléter par fetch direct les ids manquants."""
import json, re, subprocess

posts = json.load(open('/home/z/my-project/minhaj/tr-tmp/r823-canal-all-matn.json', encoding='utf-8'))
print('plage 140-175 — posts sauvés :', sorted((int(p) for p in posts if 140 <= int(p) <= 175)))

# fetch direct des ids 145..175 un par un via embed (fiable)
for pid in range(145, 176):
    r = subprocess.run(['curl', '-sL', '--max-time', '30',
                        f'https://t.me/mortgaalwsol/{pid}?embed=1&mode=tme'],
                       capture_output=True, text=True)
    h = r.stdout
    m = re.search(r'class="tgme_widget_message_text[^"]*"[^>]*>(.*?)</div>', h, re.S)
    if m:
        txt = re.sub(r'<br/?>', '\n', m.group(1))
        txt = re.sub(r'<[^>]+>', '', txt).strip()
        posts[str(pid)] = txt

out = {k: v for k, v in posts.items() if 145 <= int(k) <= 175}
print(f'\nposts 145-175 disponibles : {len(out)}')
for pid in sorted(out, key=int):
    t = ' '.join(out[pid].split())
    print(f'--- id {pid} ({len(t)} car): {t[:150]}')
json.dump(out, open('/home/z/my-project/minhaj/tr-tmp/r823-fusul-145-175.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
