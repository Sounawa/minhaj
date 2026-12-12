#!/usr/bin/env python3
"""Lectures VLM d'arbitrage — lot B (définitions, p109, p110, p113, p115, p116)."""
import sys
sys.path.insert(0, "/home/z/my-project/scripts")
from vlm import vlm

BASE = "/home/z/my-project/pdf-work/t12/"
READS = [
 ("z-defs.png", """Tableau de définitions (أقسام الغروب والشروق). Transcrivez TOUTES les cellules lettre à lettre : colonne 1 (noms: الغروب الميقاتي الحقيقي, الشروق الميقاتي الحقيقي, الغروب الشرعي, الشروق الشرعي), colonne 2 (تعريفها — les 4 définitions COMPLÈTES), colonne 3 (الفرق بينهما — 2 textes). Attention au mot fragile dans la def du الغروب الشرعي : « من أعلى نقطة في البد / البدء / المرئي بلا محالة » — regardez ce mot de près et dites ce qui est imprimé."""),
 ("z-p109-top.png", """Transcrivez le titre ب ــ صورة الغروب والشروق بتصويرهما (mot exact : بتوعيهما/بتصويرهما ?) et le paragraphe suivant lettre à lettre jusqu'à la fin visible. Mots fragiles : « يُبقى الفرق » (بيقي ?), « نُقصانه » (نقصانه ?), la phrase avec الزمان que la lumière met... transcrivez EXACTEMENT ce qui est imprimé."""),
 ("z-p109-bot.png", """Transcrivez le paragraphe lettre à lettre (suite). Fragile : « فهو الزمان » (le VLM a lu « ف Automne »!), « وقد قدر بعضهم ذلك بدرجتين (08 دقائق) تمكينا », « وبعضهم بدرجتين وربع (09 دقائق) », « وبعضهم بدرجتين ونصف (أي ما يعادل 10 دقائق) », « إضافة عشر دقائق (10) للغروب الحقيقي، وطرح ثماني دقائق (08) وتسمى الدقائق الشعاعية من حصة الشروق الحقيقي » — vérifiez chaque nombre et parenthèse."""),
 ("z-p110-rules.png", """Deux cadres côte à côte : قاعدة استخراج حصة شروق الشمس (droite) et قاعدة استخراج حصة غروب الشمس (gauche). Pour CHACUN transcrivez: 1) le titre exact, 2) le texte complet lettre à lettre. Fragile : le premier dit نأخذ نصف قوس الليل OU نصف قوس النهار ? Et la mention الدقائق الشعاعية (08′) avec « وهي المدة التي يقطع فيها الضوء المسافة بين الشمس والأرض وهي بالضبط (08 دقائق و20 ثانية) »."""),
 ("z-p110-conv.png", """Le cadre قاعدة تحويل وصرف الدرجات الفلكية وكسورها إلى الساعات : transcrivez le texte COMPLET lettre à lettre. Fragiles: « وإذا كانت الأدراج أقل من خمسة عشر » (le VLM a lu وإن/إين), « فاقسمها على خمسة عشر », « اضربه في أربعة يكون دقائق من ساعة », « ثوانى دقائق الساعات »."""),
 ("z-p113-mid.png", """Transcrivez: 1) l'encadré كيف يؤخذ تعديل الزمن من الجدول؟ + sa réponse lettre à lettre (fragile: « ثم تدخل بيومك في طولِه » — طولله/طوله ? et « فما التقى عليه الطول والعرض داخل الجدول فهو تعديل الزمن »), 2) la rubrique ب ــ طول البلد : + son texte (« نجبرها إلى دقيقة واحدة إن كانت 30″ ثانية أو أكثر » — vérifiez), 3) le début de ج ــ قاعدة استخراج الفرق بين الساعتين."""),
 ("z-p113-bot.png", """Le cadre ج ــ قاعدة استخراج الفرق بين الساعتين : transcrivez TOUT lettre à lettre. Fragiles: « فخذ طول البلد المحول إلى ساعات » (المصول/المحول ?), « وزد عليه تعديل الزمن إن كان موجبا، أو انقص منه تعديل الزمن إن كان سالبا », « ثم تزيده دائما على الحصص المحلية الحقيقية في يومك (الغروب، والشروق، والظهر، والعصر، والفجر، والعشاء) », la clause d'exception « إلا في حالة: أن يكون تعديل الزمن أكثر من طول البلد، وأن يكون سالبا، فحينئذ طرح الفرق بعد استخراجه من جميع الحصص... », « وكل ما ذكر خاص بالأطوال الغربية عن خط غرينتش؛ لأن موقع المغرب غربي بالنسبة لهذا الخط، ويعكس العمل في البلاد الشرقية عن خط غرينتش. » ET la formule encadrée: الفرق بين الساعتين = طول البلد مصروفا إلى ساعات ± تعديل الزمن (mot exact après البلد: مصروف/مصول/محول/مصول ?)."""),
 ("z-p115-taq.png", """Transcrivez la rubrique التقويم (ou تقويم مكتسباتي ?) et ses 3 items LETTRE À LETTRE. Item 2 : « أحول نصف قوس النهار 110°.05′ إلى ساعات » — regardez le nombre : 110°.05′ ou 10°.05′ ou 105°...? (notation arabe RTL possible). Item 3 complet."""),
 ("z-p116-ist.png", """Transcrivez: 1) la rubrique الاستثمار exacte, 2) la phrase d'intro, 3) le tableau à 6 colonnes: en-têtes exactes + les 3 lignes de données (عرض البلد, طول البلد, ميل الشمس) avec les nombres EXACTS (notation RTL : ٣٤°.٠٤′ ? ٥°.٠١′ ? ١٠°.٢٥′ ?). Dites si les colonnes de réponse sont vides."""),
 ("z-p116-iq.png", """Transcrivez la rubrique الإعداد القبلي (exacte) et TOUT son texte (1 ou 2 items ?) lettre à lettre."""),
]
for img, prompt in READS:
    print(f"\n##### {img} #####", flush=True)
    print(vlm(BASE + img, prompt), flush=True)
