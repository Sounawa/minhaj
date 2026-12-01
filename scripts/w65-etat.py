"""W65 : état exact des 7 livres de la carte R777 (html / htmlFr / pdfOnly)."""
import json, os

CLONE = '/home/z/my-project/push-work/minhaj'
LIVRES = f'{CLONE}/content/books'
CIBLES = ['fiqh-3es', 'tafsir-3es', 'tafsir-tanawi-3', 'tajwid-3es',
          'usul-fiqh-tanawi-2', 'usul-fiqh-tanawi-3', 'fikr-islami-tanawi-1']
L = ['livre: total | complet(html+htmlFr) | ar-seul(html sans fr) | pdfOnly-sans-html | pdfOnly-avec-html']
for nom in CIBLES:
    d = json.load(open(f'{LIVRES}/{nom}.json', encoding='utf-8'))
    complet = ar_seul = po_seul = po_html = 0
    for x in d['lessons']:
        html, fr, po = x.get('html'), x.get('htmlFr'), x.get('pdfOnly')
        if po:
            if html:
                po_html += 1
            else:
                po_seul += 1
        elif html and fr:
            complet += 1
        elif html:
            ar_seul += 1
        else:
            po_seul += 1  # ni html ni fr ni flag
    L.append(f'{nom}: {len(d["lessons"])} | complet={complet} | ar-seul={ar_seul} | po-sans-html={po_seul} | po-avec-html={po_html}')
with open('/home/z/my-project/work/w65-etat.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(L) + '\n')
print('écrit')
