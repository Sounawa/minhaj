#!/usr/bin/env bash
# W75 force : re-lecture forcée de pages garbled — remplace si la nouvelle lecture
# contient le signal qualité (۞ versets) absent de l'ancienne, sinon garde standard.
# Usage: w75-force.sh <page> [<page>...]
cd /tmp/tanawi3
mkdir -p j3 v2
for p in "$@"; do
  n=$(printf '%03d' "$p")
  jpg="j3/p-$n.jpg"
  if [ ! -f "$jpg" ]; then
    pdftoppm -f "$p" -l "$p" -r 300 -jpeg -jpegopt quality=88 \
      /home/z/my-project/push-work/minhaj/content/textbooks-src/tafsir-3-thanawi_text.pdf j3/x
    mv "j3/x-$n.jpg" "$jpg" 2>/dev/null || mv "j3/x-$p.jpg" "$jpg"
  fi
  python3 - "$p" "$jpg" <<'PYEOF'
import sys, json, re, subprocess
p, jpg = int(sys.argv[1]), sys.argv[2]
n = f'{p:03d}'
PROMPT = ("Transcris VERBATIM tout le texte arabe visible dans cette image (page scannée d'un "
          "fascicule scolaire marocain en arabe), ligne par ligne, de haut en bas. Les titres de "
          "section sont précédés de '## '. Les versets coraniques sont marqués par ۞ et encadrés "
          "par ﴿﴾ : transcris-les EXACTEMENT avec leur numéro entre parenthèses arabes (٨٢) à la fin. "
          "Ne saute RIEN : toutes les lignes du verset et du commentaire. AUCUNE traduction, "
          "AUCUN commentaire, N'INVENTE rien.")
r = f'v2/new-p-{n}.json'
subprocess.run(['z-ai', 'vision', '-p', PROMPT, '-i', jpg, '-o', r], capture_output=True, timeout=300)
try:
    d = json.load(open(r))
    t = d.get('answer') or d.get('choices', [{}])[0].get('message', {}).get('content') or ''
except Exception:
    t = ''
t = re.sub(r'^\s*(Actually|Let me|I\'ll|I will|Here is|Here\'s|Note :|Note:).*\n', '', t, flags=re.M)
open(f'v2/new-p-{n}.txt', 'w', encoding='utf-8').write(t)
old = open(f'v2/vlm-p-{n}.txt', encoding='utf-8').read()
q = lambda s: (s.count('[?') * 10 + (50 if re.search(r'Actually|transcribe|Note', s) else 0)
               + (30 if len(s) < 300 else 0) + (5 if '## ' not in s else 0)
               + 10 * len(re.findall(r'[A-Za-zÀ-ÿ]{2,}', s)))
sig_new = t.count('۞') + t.count('﴿')
sig_old = old.count('۞') + old.count('﴿')
if len(t) > 200 and (q(t) < q(old) or (sig_new > sig_old and sig_new >= 6 and q(t) <= q(old) + 5)):
    open(f'v2/vlm-p-{n}.txt', 'w', encoding='utf-8').write(t)
    print(f'p.{p}: FORCE-REMPLACE (q {q(old)}->{q(t)}, sig {sig_old}->{sig_new}, '
          f'[?] {old.count("[?")}->{t.count("[?")})')
else:
    print(f'p.{p}: garde ancien (q {q(old)}->{q(t)}, sig {sig_old}->{sig_new})')
PYEOF
done
echo "force terminé"
