#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R809/R810 — recroisement des citations coraniques IA-4 contre le corpus Tanzil quran-simple.

Corpus : tr-tmp/quran-simple.json (graphie standard sans diacritiques). Comparaison
mot à mot après normalisation ; en cas d'échec d'un mot, recours au « squelette »
(lettres ا و ي ة ه ت retirées) pour absorber les variantes de rasm (نعمة/نعمت,
صلاة/صلوة…). Rapport : OK / OK-squelette / ÉCHEC.
"""
import json, io, re, unicodedata

REPO = "/home/z/my-project/minhaj"
qur = json.load(io.open(f"{REPO}/tr-tmp/quran-simple.json", encoding="utf-8"))
aya_of = {}
for s in qur["data"]["surahs"]:
    aya_of[int(s["number"])] = {a["numberInSurah"]: a["text"] for a in s["ayahs"]}

SURA_ORDER = {
    "الفاتحة": 1, "البقرة": 2, "آل عمران": 3, "النساء": 4, "المائدة": 5, "الأنعام": 6, "الأعراف": 7,
    "الأنفال": 8, "التوبة": 9, "يونس": 10, "هود": 11, "يوسف": 12, "الرعد": 13, "إبراهيم": 14,
    "الحجر": 15, "النحل": 16, "الإسراء": 17, "الكهف": 18, "مريم": 19, "طه": 20, "الأنبياء": 21,
    "الحج": 22, "المؤمنون": 23, "النور": 24, "الفرقان": 25, "الشعراء": 26, "النمل": 27, "القصص": 28,
    "العنكبوت": 29, "الروم": 30, "لقمان": 31, "السجدة": 32, "الأحزاب": 33, "سبأ": 34, "فاطر": 35,
    "يس": 36, "الصافات": 37, "ص": 38, "الزمر": 39, "غافر": 40, "فصلت": 41, "الشورى": 42,
    "الزخرف": 43, "الدخان": 44, "الجاثية": 45, "الأحقاف": 46, "محمد": 47, "الفتح": 48,
    "الحجرات": 49, "ق": 50, "الذاريات": 51, "الطور": 52, "النجم": 53, "القمر": 54, "الرحمن": 55,
    "الواقعة": 56, "الحديد": 57, "المجادلة": 58, "الحشر": 59, "الممتحنة": 60, "الصف": 61,
    "الجمعة": 62, "المنافقون": 63, "التغابن": 64, "الطلاق": 65, "التحريم": 66, "الملك": 67,
    "القلم": 68, "الحاقة": 69, "المعارج": 70, "نوح": 71, "الجن": 72, "المزمل": 73, "المدثر": 74,
    "القيامة": 75, "الإنسان": 76, "المرسلات": 77, "النبأ": 78, "النازعات": 79, "عبس": 80,
    "التكوير": 81, "الانفطار": 82, "المطففين": 83, "الانشقاق": 84, "البروج": 85, "الطارق": 86,
    "الأعلى": 87, "الغاشية": 88, "الفجر": 89, "البلد": 90, "الشمس": 91, "الليل": 92, "الضحى": 93,
    "الشرح": 94, "التين": 95, "العلق": 96, "القدر": 97, "البينة": 98, "الزلزلة": 99, "العاديات": 100,
    "القارعة": 101, "التكاثر": 102, "العصر": 103, "الهمزة": 104, "الفيل": 105, "قريش": 106,
    "الماعون": 107, "الكوثر": 108, "الكافرون": 109, "النصر": 110, "المسد": 111, "الإخلاص": 112,
    "المنافقون": 63, "اللهب": 111, "الفلق": 113, "الناس": 114, "التفحيم": 41, "النعم": 110,
}

def norm(t):
    t = unicodedata.normalize("NFC", t)
    t = re.sub(r"[\u064B-\u065F\u0670\u06D6-\u06ED\u0640\u06DF\u06E0-\u06E8\u06EA-\u06EC]", "", t)
    t = t.replace("\u0671", "ا").replace("\u0672", "ا").replace("\u0673", "ا")
    t = t.replace("أ", "ا").replace("إ", "ا").replace("آ", "ا").replace("ٱ", "ا")
    t = t.replace("ة", "ه").replace("ى", "ي").replace("ؤ", "و").replace("ئ", "ي")
    t = re.sub(r"[^\u0621-\u064A ]", "", t)
    t = re.sub(r"\s+", " ", t).strip()
    return t

def skel(w):
    return re.sub(r"[اويهت]", "", w)

def wseq_eq(a, b, skeleton_ok=True):
    """Séquences égales mot à mot ; fallback squelette si un mot diffère."""
    if len(a) != len(b):
        return False
    diffs = 0
    for x, y in zip(a, b):
        if x == y:
            continue
        if skeleton_ok and skel(x) == skel(y) and skel(x):
            diffs += 1
            if diffs > max(1, len(a) // 3):
                return False
        else:
            return False
    return True

# flux concaténé par sourate : mots + (sourate, verset) par position
stream = {}
for sn, ayas in aya_of.items():
    words_pos = []
    for an in sorted(ayas):
        for w in norm(ayas[an]).split():
            words_pos.append((w, sn, an))
    stream[sn] = words_pos

words = {}
for sn, wp in stream.items():
    for pos, (w, _, _) in enumerate(wp):
        words.setdefault(w, []).append((sn, pos))

def find_seq(seq):
    """retourne [(sourate, verset_debut, verset_fin, pos)] pour chaque occurrence."""
    hits = []
    for sn, pos in words.get(seq[0], []):
        wp = stream[sn]
        if pos + len(seq) > len(wp):
            continue
        seg = wp[pos:pos + len(seq)]
        if wseq_eq([w for w, _, _ in seg], seq):
            ays = [an for _, an in [w[1:] for w in wp[pos:pos + len(seq)]]] if False else [x[2] for x in wp[pos:pos + len(seq)]]
            hits.append((sn, min(ays), max(ays), pos))
    return hits

REF = r"\(([^()]{2,60}?)\s+([\d]{1,3})(?:\s*[-–]\s*([\d]{1,3}))?\)"
total, ok_n, skel_n, fail_n = 0, 0, 0, 0
report = []
for slug in ("qiyam6-ia4", "qiyam5-ia4"):
    data = json.load(io.open(f"{REPO}/tr-tmp/{slug}.json", encoding="utf-8"))
    for doc, s in sorted(data.items(), key=lambda kv: kv[0]):
        ar = s["html"]
        for m in re.finditer(r"﴿([^﴾]+)﴾", ar):
            total += 1
            quote = m.group(1)
            tail = ar[m.end():m.end() + 160]
            rm = re.search(REF, tail)
            if not rm:
                fail_n += 1
                report.append((doc, quote[:38], "REF ABSENTE après le verset"))
                continue
            sname = rm.group(1).strip()
            a1 = int(rm.group(2)); a2 = int(rm.group(3) or rm.group(2))
            sn = SURA_ORDER.get(sname)
            if sn is None:
                cand = [k for k in SURA_ORDER if k.startswith(sname[:4])]
                sn = SURA_ORDER[cand[0]] if len(cand) == 1 else None
            seq = norm(quote).split()
            hits = find_seq(seq)
            ok_here = [h for h in hits if h[0] == sn and a1 <= h[1] <= a2]
            if ok_here:
                ok_n += 1
            elif hits:
                skel_n += 1
                report.append((doc, quote[:38], f"OK mais réf ailleurs : {hits[:2]} vs ({sname} {a1}-{a2})"))
            else:
                fail_n += 1
                report.append((doc, quote[:38], f"ÉCHEC vs ({sname} {a1}-{a2}) — seq: {' '.join(seq[:6])}…"))

print(f"citations : {total} | OK : {ok_n} | OK-mais-réf-ailleurs : {skel_n} | échec : {fail_n}")
for r in report:
    print(f"  [{r[0]}] « {r[1]}… » — {r[2]}")
