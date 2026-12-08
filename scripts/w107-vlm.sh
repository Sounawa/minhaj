#!/bin/bash
# W107 — VLM 300 dpi demi-pages p.47-58 (leçons 600-601, الشورى 25-32)
cd /home/z/my-project
PROMPT="هذه نصف صفحة من كتاب مدرسي مغربي للتفسير (التسهيل لعلوم التنزيل لابن جزي)، التعليم العتيق. انسخ النص العربي حرفياً كما هو مطبوع، بنفس ترتيب الفقرات والعناوين. التزم الآتي بدقة: (1) انسخ آيات القرآن حرفياً بعلامات الإعراب والترقيم بين ﴿﴾ مع أسماء السور، دون تصحيح ودون إعادة صياغة؛ (2) اكتب كل عنوان رئيسي (تمهيد، الآيات، الفهم، شرح الألفاظ، استخراج المضامين، التفسير، التقويم، الاستثمار، أولاً، ثانياً، ثالثاً...) في سطر يبدأ بـ«## »؛ (3) انسخ النص تحت كل عنوان حرفياً؛ (4) القوائم المعدّدة اكتب كل بند سطراً يبدأ بـ«- »؛ (5) ما لا يُقرأ بوضوح اكتب مكانه [غير مقروء] دون تخمين؛ (6) لا تكتب أي شرح أو تعليق أو مقدمة خارج النص المنقول. إذا كان النصف يحتوي صورة تعبيرية أو فراغاً فقل ذلك فقط."
for f in /home/z/my-project/work/w107/hp-0*.png; do
  b=$(basename "$f" .png)
  out=/home/z/my-project/work/w107/$b.txt
  [ -s "$out" ] && { echo "$b déjà"; continue; }
  for try in 1 2 3; do
    z-ai vision -p "$PROMPT" -i "$f" > "$out.raw" 2> "$out.err"
    python3 -c "
import json,re,sys
r=open('$out.raw',encoding='utf-8').read()
m=re.search(r'\{',r)
c=None
if m:
    try: c=json.loads(r[m.start():])['choices'][0]['message']['content']
    except Exception: c=None
if c and len(c)>80:
    open('$out','w',encoding='utf-8').write(c)
    print('$b:',len(c),'car'); sys.exit(0)
sys.exit(1)" && break
    echo "  retry $try $b"; sleep 40
  done
done
echo "VLM W107 terminé:"; ls /home/z/my-project/work/w107/hp-*.txt 2>/dev/null | wc -l
