#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# R870 phase 3 — fiqh-1ep : mot arabe à côté de chaque translittération
# (« français phonétique et arabe pour ce type de mot » — consigne utilisateur)
# Table ancrée sur les formes du tirage (sondes strip-harakat) ; formes standards pour
# les termes absents du matn (tanāḥnuḥ, tasāwub, tidāl, āmīn, fawāʾit…).
# Application : PREMIÈRE occurrence par leçon ; insertion convention du livre :
#   dans des parenthèses existantes → (<em>terme</em> <span>ar</span>)
#   sinon                          → <em>terme</em> <span>(ar)</span>
import json, re, sys

F = "/home/z/my-project/minhaj-repo/content/books/fiqh-1ep.json"
d = json.load(open(F, encoding="utf-8"))
docs = ([d["intro"]] if d.get("intro") else []) + d["lessons"]

LEX = {
 # ---- termes techniques de la ṭahāra ----
 "waḍakh":"وَضَخ", "ṭahāra":"طَهَارَة", "ṭahārat":"طَهَارَة", "wuḍūʾ":"وُضُوء",
 "ḥadath":"حَدَث", "najāsa":"نَجَاسَة", "najāsāt":"نَجَاسَات", "waḍīʾ":"وَضِيء",
 "maḍī":"مَذْي", "wadī":"وَدِيّ", "manī":"مَنِيّ", "ḥamʾa":"حَمْأَة",
 "janāba":"جَنَابَة", "ḥayḍ":"حَيْض", "nifās":"نِفَاس", "nufasāʾ":"نُفَسَاء",
 "istiḥāḍa":"اسْتِحَاضَة", "ghusl":"غُسْل", "bulūgh":"بُلُوغ", "muʿtāda":"مُعْتَادَة",
 "ṣaʿīd":"صَعِيد", "siwāk":"سِوَاك", "istichnāq":"اسْتِنْشَاق", "maḍmaḍa":"مَضْمَضَة",
 "istintār":"اسْتِنْتَار", "takhlīl":"تَخْلِيل", "muṭahhir":"مُطَهِّر", "ṭāhir":"طَاهِر",
 "nawāqiḍ":"نَوَاقِض", "muwālāt":"مُوَالَاة", "istisqāʾ":"اسْتِسْقَاء",
 "iṣfār":"إِصْفَار", "isfār":"إِصْفَار", "iṣfirār":"إِصْفِرَار", "tamādā":"تَمَادَى",
 "ṭumaʾnīna":"طُمَأْنِينَة", "mūjibāt":"مُوجِبَات", "mandūbāt":"مَنْدُوبَات",
 "makrūhāt":"مَكْرُوهَات", "farāʾiḍ":"فَرَائِض", "fawāʾit":"فَوَائِت",
 "fāʾita":"فَائِتَة", "Fāʾita":"فَائِتَة", "waḍaḥ":"وَضَخ",
 "ājurr":"آجُرّ", "naḍḥ":"نَضْح", "wujūb":"وُجُوب", "waswās":"وَسْوَاس",
 "ṭawāf":"طَوَاف", "sarāwīl":"سَرَاوِيل", "tidāl":"تِدَال", "tanāḥnuḥ":"تَنَاحْنُح",
 "tasāwub":"تَسَاوُب", "tayāmun":"تَيَمُّن", "tashmīt":"تَشْمِيت", "talqīn":"تَلْقِين",
 # ---- termes de la ṣalāt ----
 "ṣalāt":"صَلَاة", "qāma":"قَامَ", "Qāma":"قَامَ", "qunūt":"قُنُوت", "Qunūt":"قُنُوت",
 "rukūʾ":"رُكُوع", "qiyyām":"قِيَام", "takbīr":"تَكْبِير", "tasbīḥ":"تَسْبِيح",
 "tasbīh":"تَسْبِيح", "Fātiḥa":"الْفَاتِحَة", "āmīn":"آمِين", "Āmīn":"آمِين",
 "ʿichāʾ":"عِشَاء", "ṣubḥ":"صُبْح", "ḍuḥā":"ضُحَى", "khusūf":"خُسُوف",
 "Khusūf":"خُسُوف", "iʿtidāl":"اعْتِدَال", "iltifāt":"الْتِفَات", "adāʾ":"أَدَاء",
 "qaḍāʾ":"قَضَاء", "tartīb":"تَرْتِيب", "iḥrām":"إِحْرَام", "salām":"سَلَام",
 "maʾmūm":"مَأْمُوم", "masbūq":"مَسْبُوق", "muṣḥaf":"مُصْحَف",
 "Ramaḍān":"رَمَضَان", "qudsī":"قُدْسِيّ", "gharīb":"غَرِيب",
 "Ikhlāṣ":"الْإِخْلَاص", "al-Ikhlāṣ":"الْإِخْلَاص", "āyat":"آيَة",
 "al-kursī":"الْكُرْسِيّ", "al-Muʿawwidhatān":"الْمُعَوِّذَتَان",
 "al-Māʾida":"الْمَائِدَة", "kūʾayn":"كُوعَيْن", "Kūʾayn":"كُوعَيْن", "kūʾ":"كُوع",
 "ḥāfiẓ":"حَافِظ", "ḥāḍat":"حَاضِض", "fuqahāʾ":"فُقَهَاء", "faḍāʾil":"فَضَائِل",
 "jāhiliyya":"جَاهِلِيَّة", "ḥayḍ":"حَيْض", "mabādiʾ":"مَبَادِئ",
 "al-Nasāʾī":"النَّسَائِيّ", "wa-l-raqāʾiq":"وَالرَّقَائِق",
 "taḥqīq":"تَحْقِيق", "taʿlīm":"تَعْلِيم", "ʿatīq":"عَتِيق", "Dār":"دَار",
 "al-tawjīh":"التَّوْجِيه", "al-masālik":"الْمَسَالِك", "al-muʿīn":"الْمُعِين",
 "al-Muʿīn":"الْمُعِين", "wa-l-iḥkām":"وَالإِحْكَام",
 "al-Istidhkār":"الْاسْتِذْكَار", "Al-Istidhkār":"الْاسْتِذْكَار",
 "al-Tanbīh":"التَّنْبِيه", "Al-Tanbīh":"التَّنْبِيه", "al-Sharḥ":"الشَّرْح",
 "al-Talqīn":"التَّلْقِين", "Al-Talqīn":"التَّلْقِين", "al-Tawḍīḥ":"التَّوْضِيح",
 "Al-Tawḍīḥ":"التَّوْضِيح", "al-Risāla":"الرِّسَالَة", "al-turāth":"التُّرَاث",
 "al-Turāth":"التُّرَاث", "al-aḥādīth":"الْأَحَادِيث", "al-kabīr":"الْكَبِير",
 "al-kubrā":"الْكُبْرَى", "al-ṣalāt":"الصَّلَاة", "al-ṣughrā":"الصُّغْرَى",
 "al-dīn":"الدِّين", "al-Dīn":"الدِّين", "l-ḍarūrī":"الضَّرُورِيّ",
 "al-sālik":"السَّالِك", "al-thamīn":"الثَّمِين", "ʿulūm":"عُلُوم",
 "al-ʿulūm":"الْعُلُوم", "ulūm":"عُلُوم", "al-ummahāt":"الْأُمَّهَات",
 "al-ḥukkām":"الْحُكَّام", "al-khayrāt":"الْخَيْرَات", "al-iklīl":"الإِكْلِيل",
 "al-Kāfiya":"الْكَافِيَة", "al-Itqān":"الِاتْقَان", "al-Tahdhīb":"التَّهْذِيب",
 "Al-Tahdhīb":"التَّهْذِيب", "al-Tamhīd":"التَّمْهِيد", "al-Jāmiʿ":"الْجَامِع",
 "Jāmiʿ":"الْجَامِع", "Muwaṭṭaʾ":"الْمُوَطَّأ", "al-Muwaṭṭaʾ":"الْمُوَطَّأ",
 "Qayrawān":"الْقَيْرَوَان", "Irshād":"الإِرْشَاد", "Irchād":"الإِرْشَاد",
 "Istisqāʾ":"اسْتِسْقَاء", "Istīnād":"اسْتِئْنَاد", "Tuḥfat":"تُحْفَة",
 "Mawāhib":"الْمَوَاهِب", "Jawāhir":"الْجَوَاهِر", "Hidāyat":"هِدَايَة",
 "Iḥyāʾ":"إِحْيَاء", "Maṭbaʿat":"مَطْبَعَة", "Shihāb":"شِهَاب",
 "al-khayrāt":"الْخَيْرَات",
 # ---- noms propres récurrents ----
 "al-Akhḍarī":"الْأَخْضَرِيّ", "Al-Akhḍarī":"الْأَخْضَرِيّ",
 "al-Ābī":"الْآبِيّ", "al-Azharī":"الْأَزْهَرِيّ", "ʿĀshir":"عَاشِر",
 "ʿĀchir":"عَاشِر", "Masʿūd":"مَسْعُود", "ʿAlī":"عَلِيّ",
 "al-Bukhārī":"الْبُخَارِيّ", "ʿĀʾisha":"عَائِشَة", "al-Raḥmān":"الرَّحْمَن",
 "al-Mālikī":"الْمَالِكِيّ", "al-mālikī":"الْمَالِكِيّ", "al-Baghdādī":"الْبَغْدَادِيّ",
 "al-Bayhaqī":"الْبَيْهَقِيّ", "al-Bayān":"الْبَيَان", "al-Dāraquṭnī":"الدَّارَقُطْنِيّ",
 "al-Wahhāb":"الْوَهَّاب", "al-Wāḥid":"الْوَاحِد", "al-Bāqī":"الْبَاقِي",
 "al-Qāsim":"الْقَاسِم", "al-Tirmidhī":"التِّرْمِذِيّ", "Māja":"مَاجَه",
 "Saʿīd":"سَعِيد", "Fāṭima":"فَاطِمَة", "Jābir":"جَابِر", "Sufyān":"سُفْيَان",
 "Sālim":"سَالِم", "ʿAṭā":"عَطَاء", "ʿĀmir":"عَامِر", "ʿĪsā":"عِيسَى",
 "Ṣāliḥ":"صَالِح", "ʿAbbās":"عَبَّاس", "ʿAffān":"عَفَّان", "Muʿāwiya":"مُعَاوِيَة",
 "Junāda":"جُنَادَة", "Kināna":"كِنَانَة", "Khadīja":"خَدِيجَة", "Yazīd":"يَزِيد",
 "al-Qurṭubī":"الْقُرْطُبِيّ", "al-Suyūṭī":"السُّيُوطِيّ", "al-Anṣārī":"الْأَنْصَارِيّ",
 "al-Fāsī":"الْفَاسِيّ", "al-Ghifārī":"الْغِفَارِيّ", "al-Khazrajī":"الْخَزْرَجِيّ",
 "al-Maghribī":"الْمَغْرِبِيّ", "al-Nuʿmān":"النُّعْمَان", "al-Qayrawānī":"الْقَيْرَوَانِيّ",
 "al-Ṭālib":"الطَّالِب", "Ṭālib":"طَالِب", "al-Muṭṭalib":"الْمُطَّلِب",
 "al-Mubārak":"الْمُبَارَك", "al-Musabbiḥ":"الْمُسَبِّح", "al-Samīʾ":"السَّمِيع",
 "al-Karīm":"الْكَرِيم", "al-Salām":"السَّلَام", "al-Laṭīf":"اللَّطِيف",
 "al-ʿAlāʾ":"الْعَلَاء", "al-ʿUzzā":"الْعُزَّى", "al-Naḍr":"النَّضْر",
 "al-Manṣūr":"الْمَنْصُور", "al-Amīn":"الْأَمِين", "al-Qāḍī":"الْقَاضِي",
 "al-Rashīd":"الرَّشِيد", "Al-Rashīd":"الرَّشِيد", "al-ʿArabī":"الْعَرَبِيّ",
 "al-Mardasī":"الْمَرْدَاسِيّ", "al-Mardāsī":"الْمَرْدَاسِيّ", "Al-Mardāsī":"الْمَرْدَاسِيّ",
 "Al-Mardasī":"الْمَرْدَاسِيّ", "Al-Tannūkhī":"التَّنُّوخِيّ", "al-Tannūkhī":"التَّنُّوخِيّ",
 "Al-Jazūlī":"الْجَزُولِيّ", "al-Jazūlī":"الْجَزُولِيّ", "Alghaytahā":"وَالْغَيْتَهَا",
 "Allāhu":"الله", "llāh":"الله", "Subḥāna-llāh":"سُبْحَانَ الله",
 "yarḥamuka-llāh":"يَرْحَمُكَ الله", "al-salāmu":"السَّلَام",
 "al-Muṭṭalib":"الْمُطَّلِب", "al-Ḥajjāj":"الْحَجَّاج", "al-Ṣiddīq":"الصِّدِّيق",
 "al-Ṣaghīr":"الصَّغِير", "al-Ḥaṭṭāb":"الْحَطَّاب", "al-ḍaḥḥāk":"الضَّحَّاك",
 "al-Ḍaḥḥāk":"الضَّحَّاك", "Fuʾād":"فُؤَاد", "Najībawayh":"نَجِيبَاوَيْه",
 "al-Mahdawī":"الْمَهْدَوِيّ", "al-Mujtabā":"الْمُجْتَبَى", "al-Najāh":"النَّجَاح",
 "al-Naysābūrī":"النَّيْسَابُورِيّ", "al-Qushayrī":"الْقُشَيْرِيّ", "al-Qazwīnī":"الْقَزْوِينِيّ",
 "al-Ruʾaynī":"الرُّؤَيْنِيّ", "al-Ṭarābulusī":"الطَّرَابُلُسِيّ", "al-Ṭāhir":"الطَّاهِر",
 "al-Ṭiṭwānī":"الطِّطْوَانِيّ", "al-Arnaʾūṭ":"الأَرْنَئُوط", "al-Aʿẓamī":"الأَعْظَمِيّ",
 "al-Ḥalabī":"الْحَلَبِيّ", "al-Khurāsānī":"الْخُرَاسَانِيّ", "al-Ḥanẓalī":"الْحَنْظَلِيّ",
 "al-Ḥasanī":"الْحَسَنِيّ", "al-Madanī":"الْمَدَنِيّ", "al-Miṣrī":"الْمِصْرِيّ",
 "al-Jazāʾirī":"الْجَزَائِرِيّ", "al-Jazā":"الْجَزَاء", "al-Jaʿfī":"الْجَعْفِيّ",
 "al-Jundī":"الْجُنْدِيّ", "al-Azdī":"الْأَزْدِيّ", "al-Dawsī":"الدَّوْسِيّ",
 "al-Hudhalī":"الْهُذَلِيّ", "al-Ḥimyarī":"الْحِمْيَرِيّ", "al-Namarī":"النَّمَرِيّ",
 "al-Salamī":"السَّلَمِيّ", "al-Silmī":"السِّلْمِيّ", "al-Andalusī":"الْأَنْدَلُسِيّ",
 "al-Barādhiʿī":"الْبَرَاذِعِيّ", "al-Barādhi":"الْبَرَاذِعِيّ",
 "al-Istīʿādhāt":"الِاسْتِعَاذَات", "al-Istī":"الِاسْتِئْذَان",
 "Bashshār":"بَشَّار", "Bashīr":"بَشِير", "Banū":"بَنُو", "Bilḥsan":"بِلْحَسَن",
 "Dīnār":"دِينَار", "Ghifār":"غِفَار", "Ghāmiʿ":"غَامِع", "Ḥamdūn":"حَمْدُون",
 "Ḥarām":"حَرَام", "Ḥijāz":"الْحِجَاز", "Baḥrayn":"الْبَحْرَيْن",
 "Ḥayḍ":"حَيْض", "Ismāʾīl":"إِسْمَاعِيل", "Ismā":"إِسْمَا", "Isnā":"إِسْنَاد",
 "Iṣfirār":"إِصْفِرَار", "Iṣfār":"إِصْفَار", "Jalāl":"جَلَال", "Junāda":"جُنَادَة",
 "Khuḍrī":"الْخُضْرِيّ", "al-Khudrī":"الْخُضْرِيّ", "Mahdī":"مَهْدِيّ",
 "Maʿrūf":"مَعْرُوف", "Maḥmūd":"مَحْمُود", "Munāwil":"مُنَاوِيل",
 "Muṣṭafā":"مُصْطَفَى", "Muṣṭafā":"مُصْطَفَى", "Nāṣir":"نَاصِر",
 "Qunūt":"قُنُوت", "Shalabī":"شَلَبِيّ", "Shākir":"شَاكِر", "Siwāk":"سِوَاك",
 "Takhlīl":"تَخْلِيل", "Tashmīt":"تَشْمِيت", "Tilāwa":"تِلَاوَة",
 "Wadī":"وَدِيّ", "Waswās":"وَسْوَاس", "Waḍaḥ":"وَضَخ", "Wāḍiḥ":"وَاضِح",
 "Zakī":"زَكِيّ", "ʿAwwād":"عَوَّاد", "ʿumūm":"عُمُوم", "ʿĀṣim":"عَاصِم",
 "Ḍiyāʾ":"ضِيَاء", "Ḥaḍariyya":"حَضَرِيَّة", "Ḥāshiyyat":"حَاشِيَة",
 "Ṭawq":"طَوْق", "Ṭā-Hā":"طه", "Ṣaʿīd":"صَعِيد", "al-Fattāḥ":"الْفَتَّاح",
 "al-Maṭbūʿ":"الْمَطْبُوع", "al-Qādir":"الْقَادِر", "al-Amīn":"الْأَمِين",
}

# correction translit : waḍaḥ → waḍakh (le matn porte الوضخ)
n_wad = 0
for x in docs:
    if not x: continue
    h = x.get("htmlFr") or ""
    if "waḍaḥ" in h:
        h = h.replace("waḍaḥ", "waḍakh")
        x["htmlFr"] = h
        n_wad += 1
print("waḍaḥ → waḍakh :", n_wad)

ins_total = 0
skipped = []
for x in docs:
    if not x: continue
    h = x.get("htmlFr") or ""
    if not h.strip(): continue
    inserted_in_doc = set()
    for term, ar in LEX.items():
        # première occurrence <em>terme</em> non suivie d'un span arabe
        m = re.search(r"<em>" + re.escape(term) + r"</em>(?!\s*<span)", h)
        if not m: continue
        # déjà inséré pour un autre terme au même endroit ?
        end = m.end()
        # dans des parenthèses existantes ?
        before = h[:m.start()].rstrip()
        in_paren = before.endswith("(")
        span = f'<span dir="rtl" lang="ar">{ar}</span>' if in_paren else f'<span dir="rtl" lang="ar">({ar})</span>'
        new = h[:end] + " " + span + h[end:]
        # vérif : ne pas créer de double span / de parenthèses cassées
        if h[end:end+12].startswith("<span"):
            skipped.append((term, "span déjà présent"))
            continue
        h = new
        inserted_in_doc.add(term)
        ins_total += 1
    if inserted_in_doc:
        x["htmlFr"] = h

print("insertions :", ins_total, "sur", len(LEX), "entrées du lexique")
if skipped:
    print("ignorées :", skipped[:10])

# ---- QA : équilibre spans, pas de parenthèses cassées, JSON valide ----
errs = []
for x in docs:
    if not x: continue
    did = x.get("docId", "?")
    h = x.get("htmlFr") or ""
    o = len(re.findall(r"<span[ >]", h)); c = len(re.findall(r"</span>", h))
    if o != c: errs.append(("span", did, f"{o}/{c}"))
    for p in re.split(r"(?=<p[ >])", h):
        if p.count("(") != p.count(")"):
            errs.append(("parenthèses", did, p[:80]))
    if re.search(r"<span[^>]*>\s*\)<span", h) or re.search(r"<span[^>]*>\(", h) and False:
        pass
import collections
par_err = [e for e in errs if e[0] == "parenthèses"]
print("équilibre parenthèses par <p> :", "OK 0" if not par_err else f"{len(par_err)} problèmes")
span_err = [e for e in errs if e[0] == "span"]
print("équilibre spans :", "OK 0" if not span_err else f"{len(span_err)} problèmes")
if par_err or span_err:
    for e in (par_err + span_err)[:15]: print("  ", e)
    sys.exit(1)

json.dump(d, open(F, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("JSON réécrit — leçons :", len(d["lessons"]))
