#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# R877 — test préalable des paires ar↔translit prévues pour la vague 17
# (vocabulaire des 27 entrées + gloses) — arbitre : pair_ok_v2.
import sys, warnings
warnings.filterwarnings('ignore')
sys.path.insert(0, '/home/z/my-project/scripts')
from r874libv2 import pair_ok_v2

PAIRS = [
    # L1
    ("matn", "مَتْن"), ("Nukhbat al-Fikr", "الفكر"), ("Ḥajar", "الحجر"),
    ("Ibn Ḥajar", "ابن الحجر"), ("ḥāfiẓ", "حَافِظ"), ("al-ʿAsqalānī", "العسقلاني"),
    # L2
    ("ġarīb", "غريب"), ("muškil", "مشكل"), ("jahāla", "الجهالة"),
    ("mağhūl al-ʿayn", "مجهول العين"), ("mağhūl al-ḥāl", "مجهول حال"),
    ("al-masṭūr", "المسطور"), ("taʿdīl", "تعديل"), ("al-Khaṭṭābī", "الخطابي"),
    ("Abū ʿUbayd", "أبو عبيد"), ("Ibn Qutayba", "ابن قتيبة"), ("Ibn Fūrak", "ابن فورك"),
    ("al-Bukhārī", "الْبُخَارِيّ"), ("al-Khaṭīb", "خطيب"), ("al-Muwaḍḍiḥ", "الْمُوَضِّحَ"),
    ("al-Wuḥdān", "الوِحْدَانَ"), ("muḥham", "مححم"), ("taṯqīq", "تثقيق"),
    # L3
    ("shādh", "الشاذ"), ("muḫtaliṭ", "المختلط"), ("lāzim", "اللازم"),
    ("ṭāʾir", "طائر"), ("ḥasan", "الحسن"), ("muʿallal", "مُعَلَّل"),
    ("takfīr", "تكفير"), ("fisq", "فِسْق"), ("bidʿa", "بدعة"), ("waḥm", "وهم"),
    ("al-Jawzajānī", "الْجَوْزَجَانِيُّ"), ("al-Nasāʾī", "النَّسَائِيّ"),
    ("sūʾ al-ḥifẓ", "سوء الحفظ"), ("mursil", "مرسل"), ("mudallis", "مدلس"),
    # L4
    ("isnād", "الإسناد"), ("marfūʿ", "مَرْفُوع"), ("mawqūf", "موقوف"),
    ("maqṭūʿ", "مَقْطُوع"), ("tābiʿī", "تابعي"), ("al-aṯar", "أثر"),
    ("musnad", "المسند الصحيح"), ("Aḥmad", "أَحْمَد"), ("ṣaḥābī", "صحابي"),
    # L5
    ("ʿulūw", "علو"), ("nuzūl", "نزول"), ("muṭlaq", "مطلق"), ("nisbī", "النِّسْبِيُّ"),
    ("muwāfaqa", "الموافق"), ("badal", "بَدَلُ"), ("musāwā", "مساوة"),
    ("muṣāfaḥa", "الْمُصَافَحَةُ"), ("aqrān", "الأَقْرَانُ"), ("mudbaj", "مدبج"),
    ("al-akābir ʿan al-aṣāġir", "أكابر عن الأصاغر"), ("Shuʿba", "شعب"),
    # L6
    ("samāʿ", "سماع"), ("taḥdīṯ", "تحديث"), ("aḫbarnī", "أَخْبِرْنِي"),
    ("qirāʾa", "قراءة"), ("anbaʾanī", "أَنْبِئْنِي"), ("nāwalanī", "ناولني"),
    ("šāfahanī", "شافهني"), ("kataba", "كَتَبَ"), ("ʿan", "عن"),
    ("munāwala", "الْمُنَاوَلَةِ"), ("ijāza", "إِجَازَة"), ("wiğāda", "الوِجَادَةِ"),
    ("waṣiyya", "الوصية"), ("iʿlām", "الأَعْلَام"), ("mağhūl", "مجهول"),
    ("maʿdūm", "المعدوم"), ("musalsal", "مسلسل"), ("ijāza ʿāmma", "إجازة عامة"),
    # L8
    ("sābiq", "السابق"), ("lāḥiq", "اللاحق"), ("muḥmal", "محمل"),
    # L9
    ("inkār", "إنكار"), ("samiʿtu", "سَمِعْتُ"), ("ḥaddaṯa", "حدث"),
    ("al-shaykh", "الشيخ"), ("man ḥaddaṯa wa-nasiya", "من حدث ونسي"),
    # L10
    ("inbāʾ", "أنباء"), ("al-ʿanʿana", "العنعنة"), ("tadlīs", "التَّدْلِيس"),
    ("thiqāt", "ثقات"), ("al-Zuhrī", "الزهري"), ("Ibn Sirīn", "ابن سيرين"),
    ("ḥaddathanī", "حدثني"),
    # L11
    ("mukātaba", "المكاتبة"), ("idhn", "إذن"),
    # L12
    ("wijāda", "الوِجَادَةِ"), ("al-iʿlām", "الأعلام"),
    # L14
    ("al-muttafiq wa-l-muftariq", "المتفق والمفترق"), ("muttafiq", "المتفق"),
    ("muftariq", "المفترق"), ("muʾtalif", "الْمُؤْتَلِفُ"), ("muḫtalif", "مختلف"),
    ("mutašābih", "المتشابه"), ("nasab", "نسب"), ("al-Mizzī", "المزي"),
    ("Taḥdhīb al-kamāl", "تهذيب الكمال"), ("Taḥdhīb al-taḥdhīb", "تهذيب التهذيب"),
    # L15
    ("ṭabaqāt", "طبقات"), ("khātima", "خاتمة"), ("rijāl", "الرجال"),
    ("jarḥ", "الجرح"), ("Ibn Saʿd", "ابن سعد"), ("Ibn Ḥibbān", "ابن حبان"),
    ("al-Ṭabaqāt al-kubrā", "الطبقات الكبرى"),
    # L16
    ("kadhdhāb", "الكذاب"), ("waḍḍāʿ", "وَضَّاعٍ"), ("dağğāl", "الدَّجَّالِ"),
    ("thiqa", "ثقة"), ("tazkiya", "تزكية"), ("shaykh", "الشيخ"),
    ("layyin", "ليّن"), ("ḥāfiẓ", "حَافِظ"),
    # L17
    ("kunya", "كنية"), ("al-Kunā wa-l-asmāʾ", "كنا والسماء"), ("Muslim", "مسلم"),
    ("al-Ḥağğāğ", "الحجاج"), ("laqab", "لقب"),
    # L18
    ("qurrāʾ", "القراء"), ("Warsh", "ورش"), ("Ḥafṣ", "حفص"),
    # L20
    ("muğarrada", "المجرّدة"), ("mufrada", "المفردة"), ("alqāb", "ألقاب"),
    ("ansāb", "الأنساب"), ("mawālī", "الموالي"), ("ḥilf", "حلف"),
    ("al-iḫwān wa-l-aḫawāt", "إخوان والأخوات"), ("muʾallaf", "مؤلف"),
    # L21
    ("majlis", "مجلس"), ("al-Kifāya", "كفاية"), ("Taqrīb", "تقريب"),
    ("al-Nawawī", "النووي"), ("al-Ağurrī", "الأجري"),
    # L22
    ("taḥammul", "تحمل"), ("tamyīz", "التمييز"), ("musmiʿ", "المسمع"),
    ("adāʾ", "أَدَاء"), ("al-Shāfiʿī", "الشافعي"), ("Mālik", "مَالِك"),
    # L23
    ("ʿarḍ", "عرض"), ("riḥla", "رحلة"), ("taṣnīf", "تصنيف"),
    ("masānīd", "الْمَسَانِيدِ"), ("abwāb", "أبواب"), ("ʿilal", "علل"),
    ("aṭrāf", "أطراف"),
    # L24
    ("asbāb wurūd", "أسباب ورود"), ("naql", "النقل"), ("maḥḍ", "محض"),
    ("Abū Yaʿlā", "أبو يعلى"), ("al-Farrāʾ", "الفراء"), ("al-Ḥanbalī", "الحنبلي"),
    ("al-Samʿānī", "السمعاني"), ("Ibn al-Jawzī", "ابن الجوزي"),
    # L25
    ("bāb", "باب"), ("Ṣaḥīḥ", "صحيح"), ("Musnad", "المسند الصحيح"),
    # L26
    ("Nuzhat al-Naẓar", "نزهة النظر"), ("mutawātir", "المتواتر"),
    ("mashhūr", "المشهور"), ("ʿazīz", "عزيز"), ("gharīb", "غَرِيب"),
    ("ṣaḥīḥ", "صحيح"), ("muʿallaq", "المعلق"), ("mursal", "مرسل"),
    ("muʿḍal", "المعضل"), ("munqaṭiʿ", "منقطع"), ("mawḍūʿ", "المَوْضُوع"),
    ("matrūk", "الْمَتْرُوكُ"), ("munkar", "منكر"), ("khabar", "الخبر"),
    ("āḥād", "الآحاد"), ("muḥkam", "محكم"),
    # L27
    ("ġarīb al-hadith", "غريب الحديث"),
]

ko = 0
for tr, ar in PAIRS:
    try:
        ok = pair_ok_v2(tr, ar)
    except Exception as ex:
        ok = f"EXC {ex}"
    if ok is not True:
        ko += 1
        print(f"KO  {tr!r} | {ar!r} -> {ok}")
print(f"{len(PAIRS)} paires testées, {ko} KO")
