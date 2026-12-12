#!/usr/bin/env python3
"""Lectures VLM d'arbitrage — lots de crops avec prompts dédiés."""
import sys
sys.path.insert(0, "/home/z/my-project/scripts")
from vlm import vlm

BASE = "/home/z/my-project/pdf-work/t12/"
READS = [
 ("z-banniere.png", """Bannière du haut de page. 1) Transcrivez le badge/titre en arabe EXACTEMENT (ex: الدرس ١٢ ou الدرس 12). 2) Transcrivez le TITRE de la leçon lettre à lettre : استخراج حصتي الغروب والشروق ou autre ? Distinguez bien حصتي (ḥ-ṣ-t-y) d'un autre mot."""),
 ("z-tamhid.png", """Encadré تمهيد. Transcrivez TOUT le texte arabe lettre à lettre, en distinguant : 1er mot après البعض (يعتقد ou يعتمد ?), le mot استخراجهما/استخراجاجهما, et les 3 questions finales. Vérifiez aussi si le cadre porte juste تمهيد ou تمهيد + autre mot."""),
 ("z-matn.png", """Cadre المتن. Transcrivez TOUT le texte arabe lettre à lettre : l'introduction قال العلامة..., le texte du matn (prose), et la référence rouge entre crochets [...]. Attention aux mots : الموفقة/المخالفة للعرض في الجهة, فزده على تسعين درجة, فاعكس العمل تحصل الحصتان أيضا."""),
 ("z-fahm.png", """Rubrique الفهم (ou autre nom ?). Transcrivez le nom exact de la rubrique puis les 2 définitions (نصف قوس النهار / نصف قوس الليل) lettre à lettre."""),
 ("z-istikhl.png", """Transcrivez: 1) la rubrique استخلص المضامين (ou استخلاص المضامين ?) et ses 2 items exacts; 2) la rubrique تتعرف على ما يأتي (ou تعرّف/ستتعرف ?) et son titre aولا : استخراج حصتي الغروب والشروق الشمسيتين بالتوقيت المحلي — transcrivez exactement; 3) le sous-titre ١- استخراج نصف قوس النهار ونصف قوس الليل et أ- القاعدة."""),
 ("z-qaida1.png", """Le CADRE (قاعدة) : transcrivez TOUT le texte arabe lettre à lettre. Attention aux mots fragiles : فزد/فقد نصف الفضلة على ٩٠ درجة, يجمع/يحصل, وانقصه من ٩٠, ييق/يحصل نصف قوس الليل, وإذا ضعفت/ضوعفت أحد النصفين حصل/حصلت القوس كاملا, ومجموع القوسين يساوي اليوم كاملا ٢٤ ساعة أو الدور ٣٦٠ درجة."""),
 ("z-amthila-start.png", """Transcrivez exactement: 1) ب- أمثلة تطبيقية :; 2) la phrase دعائية suivante (نحسب نصف قوس النهار ونصف قوس الليل لـ ١٥ فبراير الميلادي + suite éventuelle); 3) les en-têtes du tableau s'ils sont visibles."""),
 ("z-t1-right.png", """Tableau (moitié). En-têtes exacts, puis chaque ligne avec مراحل الإنجاز (colonne texte arabe) et التطبيق العملي (colonne nombres). Transcrivez les nombres EXACTEMENT comme imprimés (avec leur sens : ٠٨′.٥١° = degrés/minutes en notation arabe RTL).""")
]
for img, prompt in READS:
    print(f"\n##### {img} #####", flush=True)
    print(vlm(BASE + img, prompt), flush=True)
