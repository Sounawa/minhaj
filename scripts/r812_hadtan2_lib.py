#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R812 — lib de pose hadith-tanawi-2 (livraison IA-4 nettoyée, convention R800-R811).

Nettoyage appliqué à la matière IA-4 :
  - html (arabe) : chaque balise de travail [يُقابَل بأصل الدرس الرسمي...] / [تحرير...] /
    [يُوثَّق...] / [يُراجَع...] / [انتقاء...] est conservée avec son information de place
    et close par « — يُستبدل نصًّا من المصدر عند توافره — A REMPLACER » (convention taqtit/fikr) ;
    garbles IA-4 corrigés (liste FIXES_AR, chaque correction consignée au worklog R812).
  - htmlFr : la balise [Composition de travail...] devient mention honnête entre parenthèses ;
    la traduction intégrale des rubriques arabes est rédigée IA-1 (la synthèse IA-4 est gardée
    en tête) ; rubrique « Ce qu'il faut retenir » (3 items × 28) ajoutée ; 0 arabe dans le htmlFr.
"""
import json, io, re

REPO = "/home/z/my-project/minhaj"
BOOK = "hadith-tanawi-2"

SUFFIX = " — يُستبدل نصًّا من المصدر عند توافره — A REMPLACER]"
TAG_RE = re.compile(r"\[([^\[\]]*(?:يُقابَل|انتقاء|تحرير|يُوثَّق|يُراجَع)[^\[\]]*)\]")

NOTE_FR = ("Le cours officiel étant publié sur la plateforme ministérielle (drousseï) et le livre "
           "imprimé acquis en scan local (hadith-2-thanawi_text.pdf, 200 pages, couche texte), la matière "
           "de la leçon est une composition de travail fidèle à l'armature officielle, ancrée sur le "
           "Muwaṭṭaʾ (riwāya de Yaḥyā b. Yaḥyā al-Laythī) et le commentaire d'al-Zarqānī ; les ḥadīths "
           "sont cités au niveau de la collection, sans numérotation d'édition ; la sélection exacte et "
           "les libellés du manuel restent à confronter au cours officiel avant intégration définitive.")

RESERVE_FR = ("Réserves de confrontation : la sélection exacte des ḥadīths de départ et les libellés du "
              "manuel ministériel restent à confronter au cours officiel (plateforme drousseï) et au scan "
              "local du livre (200 p.) ; les ḥadīths cités le sont au niveau du Muwaṭṭaʾ et des collections "
              "canoniques, sans restitution de numéros d'édition ; aucune invention de contenu.")

# Garbles IA-4 corrigés IA-1 (chaque correction consignée au worklog R812).
FIXES_AR = [
    ("وبقي لحكم المنع من السلف والتفاضل أثر في مبيعات الحيوان", "وامتداد لحكم المنع من السلف والتفاضل إلى مبيعات الحيوان"),
    ("رداء الربا إما شِرك النفس (التفاضل) وإما شِرك الزمن (النساء/التأجيل)", "الربا إما ربا النفس (التفاضل) وإما ربا الزمن (النسيئة/التأجيل)"),
    ("مبادلة تمر بتمر ريبها، وإفراط تمر ببر، وأدَوِّن الشرط في كل مثال", "مبادلة تمر بتمر مثلها، ومقابلة تمر ببر، ودوِّن الحكم في كل مثال"),
    ("أن يشتري المستعجل بالثمار الواقعة بسعر ظاهر وبيعُه-المؤجل، فيقع الفخ بينه وبين المشتري", "أن يبيع المستعجل الثمار القائمة بسعر ظاهر مؤجَّل الأداء، فيقع الغبن بينه وبين المشتري"),
    ("فيتسع في بيعها التفاضل والنسيئة، وفيما إذا صار المتعاملتان متماثلتين بالصفة والمقدار", "فيتسع في بيعها التفاضل والنسيئة؛ فليست من الطعام ولا من النقد الذي قُيِّد بالمماثلة والتقابض"),
    ("أُمِر في كتاب البيوع ذكر بيع الدنانير والدراهم الوزنية", "ذُكر في كتاب البيوع بيع الدنانير والدراهم الوزنية"),
    ("فما فرَّق بين غرر يسير معتاد (كبيع الأسس الداخل في البيوت) وغرر فاحش، لا يقاس عليه", "فما فرَّق مالك بين غرر يسير معتاد (كبيع الأساس الداخل في البيوت) وغرر فاحش، فالأول لا يُمنع به"),
    ("يبقى العقد بريئًا من المكر وظلم السكوت", "يبقى العقد بريئًا من المكر وعن كتمان المعايب"),
    ("وجاء في مبقى الظاهر المالكي", "وجاء في كتاب الظاهر المالكي"),
    ("بعض التجار أرادوا التزكية عن الربا بطريق الحيلة", "بعض التجار أرادوا التحلل من الربا بطريق الحيلة"),
    ("فيكون البيع مرحلًا زيادة دولتها على النقد الحاضر", "فيكون البيع مرحلًا بزيادة مؤجَّلة على النقد الحاضر"),
    ("من المشتري أن نواياه العقدية الأولى تنصب إلى المحتاج فأر الله عنه ببيع جائز", "من المشتري أن نيَّته العقدية الأولى تنصرف إلى حاجة حقيقية، فيكون بيعه جائزًا"),
    ("والمرهوب فيه أين تكون النية استعادة النقد الحاضر بثمن مؤجل", "والمرهوب فيه ألّا تكون النية استعادة النقد الحاضر بثمن مؤجل"),
    ("الزارع المحتاج يزود قبل حصاده", "الزارع المحتاج يحتاج الزاد قبل حصاده"),
    ("فلولا السلم لاضُطِّر إلى البيع مفلسًا أو إلى بيع زرعته قائمة بغبن", "فلولا السلم لاضطُرَّ إلى بيع زرعته قائمة بغبن"),
    ("أن أُفرِّق بين المجوس فيه بضوابط", "أن أُفرِّق بين المسموح فيه بضوابط"),
    ("إن البر والشعير والتمر والزبيب والأقط (عند بعض) أصناف تشابهت", "أن البر والشعير والتمر والزبيب والأقط (عند بعضهم) أصناف تشابهت"),
    ("والشريعة تبغي بذلك", "والشريعة تقصد بذلك"),
    ("أن يخضر تاجر كل طعام السوق", "أن يحتكر تاجرٌ كل طعام السوق"),
    ("لا تنعقد إلا بقبول الأطراف الثلاثة نقدًا", "لا تنعقد إلا بقبول الأطراف الثلاثة"),
    ("يشتري الرجل القمل فيبيعه قبل أن يناله", "يشتري الرجل الطعام فيبيعه قبل أن يناله"),
    ("تمام القبض بحيث لا يقول عن السماع: إلا في مقبض غير تجدير", "تمام القبض بحيث يصير المبيع أهلًا للتداول"),
    ("لباع مالًا لم يحط به خُبرًا", "لباع مالًا لم يستوفيه"),
    ("تعي تبيين الفرق بين القبض الحقيقي والحكمي؟", "علِّل الفرق بين القبض الحقيقي والحكمي؟"),
    ("يجوز أن يقطع لك بمال رأس وأن يوكلك في الشراء بزيادة معلومة", "يجوز أن يوكَّل لك في الشراء بمال معلوم وزيادة معلومة"),
    ("أن مرابحة يتوفر فيها مقصد الشراء الصادق", "أن المرابحة يتوفر فيها مقصد الشراء الصادق"),
    ("ومالك لا يلتزم هذا بالتفصيل المعروف", "ومالك لا يلتزم هذا القيد وله فيه تفصيل معروف"),
    ("أن أضبط حكم الحوالة بالدَّين من المليء", "أن أضبط حكم الحوالة إلى المليء"),
    ("فإذا طلب منه غريم آخر أو أخير أدَّاه أحاله على دائن المدين ليستوفِيَ منه", "فإذا طلب منه غريمٌ آخر أحاله على دائنٍ له ليستوفِيَ منه"),
    ("وللربا المقابل موانع", "وللربا موانع معلومة"),
    ("جواز النساء في الدين للمليء", "جواز حوالة الدَّين إلى المليء"),
    ("فبيع للزمن بمال محرم وهو صريح ربا الجاهلية", "فهو بيع الزمن نفسه مالًا، وهو صريح ربا الجاهلية"),
    ("حدود تؤسس نقاء المعاملة المالية", "حدود تؤسس عدالة المعاملة المالية"),
    ("أن أتعرّف صور الشركة في المال، ولزوم العقود بقبول الوكالة", "أن أتعرّف صور الشركة في المال، وضوابط الوكالة في البيع والشراء"),
    ("أن أعي عدالة الشريعة في توزيع خسارة الإفلاس", "أن أستشعر عدالة الشريعة في توزيع خسارة الإفلاس"),
    ("بعد تقسيع أحكام السلف", "بعد تقسيم أحكام السلف"),
    ("والسلف فيما يقطع المنع عنه السهو بالجهالة", "والسلف فيما يتعذر فيه تحقيق الوصف"),
    ("السلف الذي يتحول إلى قرض جر نفعا", "السلف الذي يتحول إلى قرض محمَّل بنفع"),
    ("تجريف الربا وسد ذرائع الغرر", "درء الربا وسد ذرائع الغرر"),
    ("أن السوق عبادة قبل أن يكون تكسبا", "أن السوق عبادة قبل أن يكون كسبًا"),
    ("المراطلة", "المُراطَبة"),
]

FIXES_FR = [
    ("[Composition de travail à confronter au cours officiel avant intégration.]",
     "(composition de travail à confronter au cours officiel avant intégration)"),
    ("la stability immédiate", "la stabilité immédiate"),
]


def clean_ar(body):
    """Ferme les balises de travail IA-4 + applique les corrections."""
    for a, b in FIXES_AR:
        body = body.replace(a, b)
    return TAG_RE.sub(lambda m: "[" + m.group(1).strip() + SUFFIX, body)


def clean_fr_lead(body):
    """La matière FR IA-4 : corrections + mention honnête sans chaîne balise."""
    for a, b in FIXES_FR:
        body = body.replace(a, b)
    return body


def build_lesson(num, doc, ta, tf, ar_raw, fr_lead, secs, retenir):
    """secs : liste [(libellé FR, texte)] — traduction intégrale IA-1 des rubriques arabes."""
    ar = f"<h1>{ta}</h1>\n" + clean_ar(ar_raw)
    fr = [f"<h1>{tf}</h1>", f"<p>{NOTE_FR}</p>", clean_fr_lead(fr_lead)]
    for label, text in secs:
        fr.append(f"<p><strong>{label} :</strong> {text}</p>")
    fr.append(f"<p>{RESERVE_FR}</p>")
    fr.append("<h2>Ce qu’il faut retenir</h2>")
    fr.append("<ol>" + "".join(f"<li>{i}</li>" for i in retenir) + "</ol>")
    return {"docId": doc, "html": ar, "htmlFr": "\n".join(fr)}


def pose_lessons(lessons):
    """Remplit les slots créés (garde anti-écrasement)."""
    path = f"{REPO}/content/books/{BOOK}.json"
    d = json.load(io.open(path, encoding="utf-8"))
    by_id = {x["docId"]: x for x in d["lessons"]}
    done, skipped = [], []
    for l in lessons:
        x = by_id.get(l["docId"])
        if x is None:
            skipped.append((l["docId"], "slot absent")); continue
        if len(x.get("htmlFr", "") or "") > 200:
            skipped.append((l["docId"], "déjà rempli — refus d'écraser")); continue
        x["html"], x["htmlFr"] = l["html"], l["htmlFr"]
        done.append(l["docId"])
    io.open(path, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=2) + "\n")
    print(f"{BOOK}: {len(done)} pose(s) — {', '.join(done)}")
    for s in skipped:
        print(f"  SKIP {s[0]}: {s[1]}")
